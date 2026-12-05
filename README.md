# LibraryHub – Serverless library API



![Architecture](libraryhub-flow.png)

## AWS services
- **API Gateway** (REST API `libraryhub-api`) with 3 routes
- **AWS Lambda** – one Python function per route
- **DynamoDB** – table `libraryhub-books` (partition key `id`)

## Routes
| GET | `/books` | `libraryhub-get-books` | Lists all books |
| POST | `/books` | `libraryhub-add-book` | Adds a book (returns 201) |
| GET | `/books/{id}` | `libraryhub-get-book` | Gets one book (404 if not found) |
| DELETE | `/books/{id}` | `libraryhub-delete-book` | Deletes a book (404 if not found) |

## Example: add a book
POST `/books` with body:
{ "title": "Malgudi Days", "author": "R. K. Narayan", "category": "Short stories" }

## Built with
Python 3.13 







